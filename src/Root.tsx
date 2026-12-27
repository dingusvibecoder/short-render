import React from 'react';
import {Composition} from 'remotion';
import {ButtonVid} from './button/Full';
export const Root: React.FC = () => <Composition id="ButtonVid" component={ButtonVid} width={1080} height={1920} fps={30} durationInFrames={655} />;
