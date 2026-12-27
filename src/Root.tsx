import React from 'react';
import {Composition} from 'remotion';
import {MosqVid} from './mosq/Full';
export const Root: React.FC = () => <Composition id="MosqVid" component={MosqVid} width={1080} height={1920} fps={30} durationInFrames={450} />;
