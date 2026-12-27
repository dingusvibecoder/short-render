import React from 'react';
import {Composition} from 'remotion';
import {UberVid} from './uber/Full';
export const Root: React.FC = () => <Composition id="UberVid" component={UberVid} width={1080} height={1920} fps={30} durationInFrames={432} />;
